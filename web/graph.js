/* Shared book groups for offline SVG and the pinned, embedded Three.js view. */
const KnowledgeGraph=(()=>{
 'use strict';
 let disposeCurrent=()=>{};
 const palette=['#246f65','#5368a7','#98653d','#825887','#577645'];
 const relationNames={contains:'包含',prerequisite:'先備',application:'應用',analogy:'類比',contrast:'對照差異',related:'相關'};
 const relationColors={application:'#b27b30',analogy:'#9061a5',contrast:'#b45d69',prerequisite:'#a96c39',related:'#718273'};
 function model(data){
  const nodes=[],edges=[],seen=new Set(),books=data.books.map((b,i)=>({...b,index:b.mapIndex??i,color:palette[(b.mapIndex??i)%palette.length]}));
  const add=e=>{const key=[e.a,e.b,e.type,e.reason].join('|');if(!seen.has(key)){edges.push(e);seen.add(key);}};
  books.forEach(b=>nodes.push({id:'book-'+b.id,label:b.short_title,kind:'book',book:b.id,bookIndex:b.index,color:b.color,route:'#book/'+b.id}));
  data.chapters.forEach(c=>{const b=books.find(b=>b.id===c.book);nodes.push({id:'chapter-'+c.id,label:c.title,kind:'chapter',book:c.book,bookIndex:b.index,color:b.color,chapter:c.number,route:'#chapter/'+c.book+'/'+c.number});add({a:'book-'+c.book,b:'chapter-'+c.id,type:'contains',reason:'本書章節'});});
  data.lessons.forEach(l=>{const b=books.find(b=>b.id===l.book),c=data.chapters.find(c=>c.book===l.book&&c.number===l.chapter);nodes.push({id:l.id,label:l.title,kind:'concept',book:l.book,bookIndex:b.index,color:b.color,chapter:l.chapter,chapterId:'chapter-'+c.id,route:'#lesson/'+l.id});add({a:'chapter-'+c.id,b:l.id,type:'contains',reason:'本章教學小節'});});
  const map=new Map(nodes.map(n=>[n.id,n]));
  data.lessons.forEach(l=>l.related.forEach(r=>{if(map.has(r.id))add({a:l.id,b:r.id,type:r.type,reason:r.reason});}));
  for(const [a,b] of [['percentiles','boxplots'],['summation','variability'],['logarithms','additional-centers'],['variables','measurement'],['variability','variance-sum'],['linear','transform-effects']])if(map.has(a)&&map.has(b))add({a,b,type:'prerequisite',reason:'理解後者需要前者的定義或運算。'});
  edges.forEach(e=>e.cross=map.get(e.a).book!==map.get(e.b).book);
  return {books,nodes,edges};
 }
 function layout(m){
  const columns=Math.min(2,m.books.length)||1,rows=Math.ceil(m.books.length/columns),positions={},groups=[];
  m.books.forEach((b,i)=>{
   const center={x:(i%columns-(columns-1)/2)*18,y:((rows-1)/2-Math.floor(i/columns))*17,z:0};groups.push({...b,center});
   positions['book-'+b.id]={x:center.x,y:center.y+6.1,z:0};
   const chapters=m.nodes.filter(n=>n.book===b.id&&n.kind==='chapter');
   chapters.forEach((c,j)=>{
    const x=center.x+(j-(chapters.length-1)/2)*4.2,z=(j%2?.65:-.65);positions[c.id]={x,y:center.y+3.9,z};
    const lessons=m.nodes.filter(n=>n.chapterId===c.id);
    lessons.forEach((n,k)=>positions[n.id]={x:x+(k%2?.65:-.65),y:center.y+2.4-Math.floor(k/2)*1.1,z:z+(k%2?.5:-.5)});
   });
  });
  return {positions,groups,width:columns*18,height:Math.max(15,rows*17)};
 }
 function focusSet(m,id){
  const keep=new Set();if(id){keep.add(id);m.edges.filter(e=>e.a===id||e.b===id).forEach(e=>{keep.add(e.a);keep.add(e.b);});}else m.nodes.forEach(n=>keep.add(n.id));return keep;
 }
 const lineColor='#73877e';
 const labelVisible=(node,selected=null,hovered=null)=>Boolean(node.kind!=='concept'||node.id===selected||node.id===hovered);
 function lineStyle(m,edge,{bookId=null,nodeId=null}={}){
  let active=true;if(bookId){const a=m.nodes.find(n=>n.id===edge.a),b=m.nodes.find(n=>n.id===edge.b);active=a.book===bookId||b.book===bookId;}else if(nodeId)active=edge.a===nodeId||edge.b===nodeId;
  return {color:lineColor,opacity:bookId||nodeId?(active?.9:.11):.44,width:1.3};
 }
 function selection(m,id){const node=m.nodes.find(n=>n.id===id);return {node,links:m.edges.filter(e=>e.type!=='contains'&&(e.a===id||e.b===id)).map(e=>({...e,other:m.nodes.find(n=>n.id===(e.a===id?e.b:e.a))}))};}
 function flatMarkup(m,selected=null,focusedBook=null){
  const E=Charts.esc,positions={},panels=[],keep=focusSet(m,selected);let width=30,maxHeight=400;
  m.books.forEach(b=>{
   const chapters=m.nodes.filter(n=>n.book===b.id&&n.kind==='chapter'),w=Math.max(340,chapters.length*310),x=width;
   const count=Math.max(1,...chapters.map(c=>m.nodes.filter(n=>n.chapterId===c.id).length)),height=170+count*31;maxHeight=Math.max(maxHeight,height);
   panels.push({...b,x,w,height});positions['book-'+b.id]={x:x+w/2,y:58};
   chapters.forEach((c,j)=>{const cx=x+(j+.5)*w/chapters.length;positions[c.id]={x:cx,y:122};m.nodes.filter(n=>n.chapterId===c.id).forEach((n,k)=>positions[n.id]={x:cx,y:165+k*31});});width+=w+75;
  });
  let out=panels.map(b=>`<text x="${b.x+18}" y="40" fill="${b.color}" font-size="13">書籍 ${b.index+1}</text>`).join('');
  for(const e of m.edges){const a=positions[e.a],b=positions[e.b];if(!a||!b)continue;const style=lineStyle(m,e,{bookId:focusedBook,nodeId:selected});out+=`<path d="M${a.x},${a.y} Q${(a.x+b.x)/2},${e.cross?78:(a.y+b.y)/2} ${b.x},${b.y}" fill="none" stroke="${style.color}" stroke-width="${style.width}" opacity="${style.opacity}"><title>${E(relationNames[e.type]+': '+e.reason)}</title></path>`;}

  for(const n of m.nodes){const p=positions[n.id];if(!p)continue;out+=`<a href="${E(n.route)}" data-graph-node="${n.id}" tabindex="0" aria-label="選取 ${E(n.label)}"><g opacity="${keep.has(n.id)?1:.25}"><circle cx="${p.x}" cy="${p.y}" r="${n.kind==='book'?8:n.kind==='chapter'?6:4}" fill="${n.color}"/><text class="${n.kind==='concept'&&!labelVisible(n,selected)?'graph-concept-label':''}" x="${p.x}" y="${p.y+(n.kind==='concept'?15:21)}" text-anchor="middle" font-size="${n.kind==='book'?18:n.kind==='chapter'?14:11}" fill="#344c45">${E(n.label.slice(0,n.kind==='concept'?21:26))}</text><title>${E(n.label)}</title></g></a>`;}
  return `<svg viewBox="0 0 ${width} ${maxHeight+45}" style="min-width:${width}px;height:${maxHeight+45}px" role="img" aria-label="按書籍分群，點選書籍可加深相關連線的無框知識地圖">${out}</svg>`;
 }
 function mount(container,data,status,options={}){
  disposeCurrent();const m=model(data),space=layout(m);let dead=false,selected=null,focusedBook=null,renderer,group,observer,frame,flatClick;const listeners=[],meshes=[],labels=[],lines=[];
  const cleanupScene=()=>{if(frame)cancelAnimationFrame(frame);observer?.disconnect();for(const [el,event,fn] of listeners)el.removeEventListener(event,fn);listeners.length=0;group?.traverse(o=>{o.geometry?.dispose();if(o.material){o.material.map?.dispose();o.material.dispose();}});group=null;renderer?.dispose();renderer=null;};
  const removeFlat=()=>{if(flatClick)container.removeEventListener('click',flatClick);flatClick=null;};
  disposeCurrent=()=>{dead=true;removeFlat();cleanupScene();};
  const update=()=>{
   const keep=focusSet(m,selected);
   if(!renderer){container.innerHTML=flatMarkup(m,selected,focusedBook);return;}
   meshes.forEach(mesh=>{const n=mesh.userData;mesh.material.opacity=1;mesh.scale.setScalar(n.id===selected?1.45:1);});
   labels.forEach(({sprite,node})=>sprite.visible=labelVisible(node,selected));
   lines.forEach(({object,edge})=>{object.material.opacity=lineStyle(m,edge,{bookId:focusedBook,nodeId:selected}).opacity;});
  };
  function focusBook(id){if(dead||!m.books.some(b=>b.id===id))return;focusedBook=focusedBook===id?null:id;selected=null;update();options.onBookFocus?.(focusedBook);if(focusedBook)options.onSelect?.(selection(m,'book-'+id));return focusedBook;}
  function select(id){const node=m.nodes.find(n=>n.id===id);if(dead||!node)return;if(node.kind==='book'){focusBook(node.book);return;}focusedBook=null;selected=id;options.onBookFocus?.(null);update();options.onSelect?.(selection(m,id));}

  const flat=()=>{removeFlat();container.classList.add('graph-flat');container.innerHTML=flatMarkup(m,selected,focusedBook);flatClick=e=>{const a=e.target.closest('[data-graph-node]');if(a){e.preventDefault();const id=a.dataset.graphNode;select(id);if(e.detail===0)container.querySelector('[data-graph-node="'+id+'"]')?.focus();}};container.addEventListener('click',flatClick);};
  const controller={select,focusBook,clearSelection(){if(dead)return;selected=null;focusedBook=null;options.onBookFocus?.(null);update();}};
  if(!m.nodes.length){container.innerHTML='<p class="empty">此版本尚無可閱讀的知識節點。</p>';status('尚無可閱讀的知識節點。');return controller;}
  flat();status('平面圖已按書籍分群；可點選概念查看連結理由，左右捲動查看其他書籍。');
  const THREE=globalThis.THREE;if(!THREE||!container.isConnected)return controller;
  try{
   renderer=new THREE.WebGLRenderer({antialias:true,alpha:true});group=new THREE.Group();const scene=new THREE.Scene(),camera=new THREE.PerspectiveCamera(43,1,.1,500);scene.add(group);camera.position.set(0,.5,40);camera.lookAt(0,0,0);renderer.setPixelRatio(Math.min(globalThis.devicePixelRatio||1,2));removeFlat();container.classList.remove('graph-flat');container.innerHTML='';container.append(renderer.domElement);renderer.domElement.setAttribute('aria-label','書籍分群立體圖，可拖曳旋轉、縮放；下方有概念選取按鈕與連結理由');
   const tip=document.createElement('div');tip.className='graph-tooltip';tip.textContent='拖曳旋轉 · 滾輪縮放 · 點選概念查看關聯';container.append(tip);
   for(const n of m.nodes){const p=space.positions[n.id],mesh=new THREE.Mesh(new THREE.SphereGeometry(n.kind==='book'?.3:n.kind==='chapter'?.21:.12,12,10),new THREE.MeshBasicMaterial({color:n.color,transparent:true,opacity:1}));mesh.position.set(p.x,p.y,p.z);mesh.userData=n;group.add(mesh);meshes.push(mesh);
    const canvas=document.createElement('canvas');canvas.width=768;canvas.height=90;const ctx=canvas.getContext('2d');ctx.font=(n.kind==='book'?'bold 56px':n.kind==='chapter'?'48px':'38px')+' "Microsoft JhengHei",sans-serif';ctx.textAlign='center';ctx.fillStyle=n.kind==='book'?n.color:'#304f46';ctx.fillText(n.kind==='book'?'書籍 '+(n.bookIndex+1)+' · '+n.label.slice(0,16):n.kind==='chapter'?'第 '+n.chapter+' 章':n.label.slice(0,18),384,56);const texture=new THREE.CanvasTexture(canvas),sprite=new THREE.Sprite(new THREE.SpriteMaterial({map:texture,depthTest:false}));sprite.position.copy(mesh.position).add(new THREE.Vector3(0,n.kind==='book'?.65:.5,0));sprite.scale.set(n.kind==='book'?11.6:n.kind==='chapter'?10.2:8.5,n.kind==='book'?1.45:n.kind==='chapter'?1.2:1,1);sprite.visible=n.kind!=='concept';group.add(sprite);labels.push({sprite,node:n});
   }
   for(const e of m.edges){const pa=space.positions[e.a],pb=space.positions[e.b];if(!pa||!pb)continue;const a=new THREE.Vector3(pa.x,pa.y,pa.z),b=new THREE.Vector3(pb.x,pb.y,pb.z);let object;
    const points=e.cross?new THREE.QuadraticBezierCurve3(a,new THREE.Vector3((a.x+b.x)/2,Math.max(a.y,b.y)+2.4,2.1),b).getPoints(28):[a,b];object=new THREE.Line(new THREE.BufferGeometry().setFromPoints(points),new THREE.LineBasicMaterial({color:lineColor,transparent:true,opacity:.44}));

    group.add(object);lines.push({object,edge:e});
   }
   const ray=new THREE.Raycaster(),pointer=new THREE.Vector2();let start=null,last=null,drag=false,zoom=1,baseDistance=40;
   const pick=ev=>{const rect=renderer.domElement.getBoundingClientRect();pointer.set((ev.clientX-rect.left)/rect.width*2-1,-(ev.clientY-rect.top)/rect.height*2+1);ray.setFromCamera(pointer,camera);return ray.intersectObjects(meshes).find(x=>x.object.material.opacity>.2)?.object.userData;};
   const down=e=>{start={x:e.clientX,y:e.clientY};last=start;drag=false;renderer.domElement.setPointerCapture(e.pointerId);};
   const move=e=>{if(start){if(Math.hypot(e.clientX-start.x,e.clientY-start.y)>4)drag=true;group.rotation.y+=(e.clientX-last.x)*.005;group.rotation.x=Math.max(-.9,Math.min(.9,group.rotation.x+(e.clientY-last.y)*.004));last={x:e.clientX,y:e.clientY};}else{const n=pick(e);tip.textContent=n?m.books.find(b=>b.id===n.book).short_title+' · '+n.label:'拖曳旋轉 · 滾輪縮放 · 點選概念查看關聯';renderer.domElement.style.cursor=n?'pointer':'grab';labels.forEach(({sprite,node})=>{sprite.visible=labelVisible(node,selected,n?.id);});}};
   const leave=()=>labels.forEach(({sprite,node})=>{sprite.visible=labelVisible(node,selected);});
   const up=e=>{if(start&&!drag){const n=pick(e);if(n)select(n.id);}start=null;};const cancel=()=>{start=null;};
   const wheel=e=>{e.preventDefault();zoom=Math.max(.5,Math.min(2.5,zoom+e.deltaY*.0015));camera.position.z=baseDistance*zoom;};
   for(const [event,fn] of [['pointerdown',down],['pointermove',move],['pointerup',up],['pointercancel',cancel],['pointerleave',leave],['wheel',wheel]]){renderer.domElement.addEventListener(event,fn,event==='wheel'?{passive:false}:undefined);listeners.push([renderer.domElement,event,fn]);}renderer.domElement.style.touchAction='none';
   const resize=()=>{if(dead||!container.clientWidth)return;const w=container.clientWidth,h=container.clientHeight;renderer.setSize(w,h);camera.aspect=w/h;baseDistance=Math.max(space.height/2,space.width/(2*camera.aspect))/Math.tan(43*Math.PI/360)+4;camera.position.z=baseDistance*zoom;camera.updateProjectionMatrix();};observer=new ResizeObserver(resize);observer.observe(container);resize();
   const draw=()=>{if(dead||!renderer)return;frame=requestAnimationFrame(draw);renderer.render(scene,camera);};update();draw();status('無框立體圖已載入；點選書籍名稱加深相關線條。選取概念後，下方顯示完整關係與理由。');
  }catch{cleanupScene();if(!dead&&container.isConnected){flat();status('此環境未能使用立體圖，已保留相同書籍分群與選取功能的平面圖。');}}
  return controller;
 }
 return {model,layout,focusSet,labelVisible,lineStyle,selection,flatMarkup,relationNames,relationColors,mount,dispose:()=>disposeCurrent()};
})();
