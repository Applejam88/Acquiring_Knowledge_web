/* Exercise the real 3D controller with renderer substitutes; this is not WebGL QA. */
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict'),{Charts}=require('../web/stats.js');
const root=path.resolve(__dirname,'..'),data=JSON.parse(fs.readFileSync(path.join(root,'index.html'),'utf8').match(/<script id="wiki-data" type="application\/json">([\s\S]*?)<\/script>/)[1]);
const sprites=[],handlers={};
class V{constructor(x=0,y=0,z=0){this.set(x,y,z);}set(x,y,z){Object.assign(this,{x,y,z});return this;}copy(v){return this.set(v.x,v.y,v.z);}add(v){this.x+=v.x;this.y+=v.y;this.z+=v.z;return this;}}
class G{constructor(){this.children=[];this.rotation={x:0,y:0};}add(o){this.children.push(o);}traverse(fn){fn(this);this.children.forEach(o=>o.traverse?o.traverse(fn):fn(o));}}
class Material{constructor(o){Object.assign(this,o);}dispose(){}}
class Object3D{constructor(geometry,material){this.geometry=geometry;this.material=material;this.position=new V();this.scale={set(){},setScalar(){}};}}
const canvas={style:{},setAttribute(){},setPointerCapture(){},getBoundingClientRect(){return {left:0,top:0,width:1200,height:540};},addEventListener:(n,f)=>handlers[n]=f,removeEventListener:n=>delete handlers[n]};
const THREE={Group:G,Scene:G,Vector3:V,Vector2:V,WebGLRenderer:class{constructor(){this.domElement=canvas;}setPixelRatio(){}setSize(){}render(){}dispose(){}},PerspectiveCamera:class{constructor(){this.position=new V();}lookAt(){}updateProjectionMatrix(){}},Mesh:Object3D,Line:Object3D,MeshBasicMaterial:Material,LineBasicMaterial:Material,SpriteMaterial:Material,CanvasTexture:class{dispose(){}},Sprite:class extends Object3D{constructor(m){super(null,m);sprites.push(this);}},SphereGeometry:class{dispose(){}},BufferGeometry:class{setFromPoints(){return this;}dispose(){}},QuadraticBezierCurve3:class{constructor(a,c,b){this.a=a;this.b=b;}getPoints(){return [this.a,this.b];}},Raycaster:class{setFromCamera(){}intersectObjects(){return [];}}};
const context={THREE,Charts,console,requestAnimationFrame:()=>1,cancelAnimationFrame(){},ResizeObserver:class{constructor(f){this.f=f;}observe(){this.f();}disconnect(){}},document:{createElement(name){if(name==='canvas')return {getContext:()=>({fillText(){}})};return {style:{}};}}};
vm.createContext(context);vm.runInContext(fs.readFileSync(path.join(root,'web/graph.js'),'utf8')+'\nglobalThis.graph=KnowledgeGraph;',context);
const host={innerHTML:'',isConnected:true,clientWidth:1200,clientHeight:540,classList:{add(){},remove(){}},append(){},addEventListener(){},removeEventListener(){}};
const m=context.graph.model(data),control=context.graph.mount(host,data,()=>{});assert.equal(sprites.length,m.nodes.length,'3D path actually executed');
const shownConcepts=()=>sprites.flatMap((s,i)=>m.nodes[i].kind==='concept'&&s.visible===true?[m.nodes[i].id]:[]);
function checked(){assert.ok(sprites.every(s=>typeof s.visible==='boolean'),'Every actual Sprite visibility must be Boolean');}
checked();assert.deepEqual(shownConcepts(),[]);
control.focusBook('online-statistics');checked();assert.deepEqual(shownConcepts(),[]);
control.focusBook('python');checked();assert.deepEqual(shownConcepts(),[]);
control.select('py-variables');checked();assert.deepEqual(shownConcepts(),['py-variables']);
handlers.pointermove({clientX:10,clientY:10});checked();assert.deepEqual(shownConcepts(),['py-variables']);
handlers.pointerleave();checked();assert.deepEqual(shownConcepts(),['py-variables']);
control.clearSelection();checked();assert.deepEqual(shownConcepts(),[]);
context.graph.dispose();assert.equal(handlers.pointermove,undefined);
console.log('PASS 3D controller regression: book toggles, concept selection, hover, leave and reset never reveal all labels (renderer substitutes).');
