/* MIT project code. A finite set of original teaching demonstrations, not a Python interpreter. */
const TraceEngine=(()=>{
 const value=(v,type=typeof v==='string'?'str':Number.isInteger(v)?'int':'float')=>({value:v,type});
 const display=v=>v.type==='str'?String(v.value):v.type==='float'&&Number.isInteger(v.value)?String(v.value)+'.0':String(v.value);
 const number=(v,d,min,max)=>Number.isFinite(Number(v))?Math.max(min,Math.min(max,Math.round(Number(v)))):d;
 function build(scene,options={}){
  let locals={},output=[],steps=[],code=[];
  const step=(line,reason,updates={},emit=[],error=null)=>{locals={...locals,...updates};output=[...output,...emit];steps.push({line,reason,locals:structuredClone(locals),output:[...output],error});};
  if(scene==='binding'){
   const price=number(options.price,30,0,1000),count=number(options.count,2,0,20),nextPrice=price+10;
   code=[`price = ${price}`,`count = ${count}`,'total = price * count',`price = ${nextPrice}`,'print(total)','total = price * count','print(total)'];
   step(0,'名稱 price 參照這個整數。',{price:value(price)});step(1,'建立 count，不影響 price。',{count:value(count)});step(2,`先計算 ${price} × ${count}，把結果指定給 total。`,{total:value(price*count)});step(3,'price 已更新；total 沒有重新計算。',{price:value(nextPrice)});step(4,'輸出先前算出的 total。',{},[String(price*count)]);step(5,'重新計算右側，才更新 total。',{total:value(nextPrice*count)});step(6,'輸出重新指定後的結果。',{},[String(nextPrice*count)]);
  }else if(scene==='division'){
   const minutes=number(options.minutes,59,0,180);code=[`minutes = ${minutes}`,'hours = minutes / 60','whole_hours = minutes // 60','print(hours)','print(whole_hours)'];
   step(0,'記錄分鐘數。',{minutes:value(minutes)});step(1,'Python 3 的一般除法，此例結果型別為 float。',{hours:value(minutes/60,'float')});step(2,'兩個整數作向下取整除法，得到整數。',{whole_hours:value(Math.floor(minutes/60))});step(3,'輸出一般除法結果。',{},[display(locals.hours)]);step(4,'輸出完整小時數；這與原書舊版 / 的習慣要分開。',{},[display(locals.whole_hours)]);
  }else if(scene==='strings'){
   const name=['小林','同學','朋友'].includes(options.name)?options.name:'小林',repeat=number(options.repeat,3,0,5);code=[`name = "${name}"`,'message = "早安，" + name',`cheer = "加油！" * ${repeat}`,'print(message)','print(cheer)'];
   step(0,'引號內是字串，沒有把名稱當成要計算的式子。',{name:value(name)});step(1,'字串串接不自動插入空白。',{message:value('早安，'+name)});step(2,'字串乘以整數表示重複；零次得到空字串。',{cheer:value('加油！'.repeat(repeat))});step(3,'print 顯示內容，不顯示邊界引號。',{},[locals.message.value]);step(4,'將重複後的字串顯示出來。',{},[locals.cheer.value]);
  }else if(scene==='precedence'){
   code=['print(2 + 3 * 4)','print((2 + 3) * 4)','print(2 ** 3 ** 2)','print((-2) ** 2)'];step(0,'先算 3×4＝12，再算 2＋12。',{},['14']);step(1,'先算括號 2＋3＝5，再乘 4。',{},['20']);step(2,'次方由右向左：3**2＝9，再算 2**9。',{},['512']);step(3,'括號使 −2 成為平方的底數。',{},['4']);
  }else if(scene==='debugging'){
   const kind=['syntax','runtime','semantic'].includes(options.kind)?options.kind:'runtime';
   if(kind==='syntax'){code=['print(1)','print(2 + )'];step(1,'整份腳本在執行前解析失敗，因此第一行也沒有輸出。',{},[],'SyntaxError（示意；實際錯誤訊息依 Python 版本而異）');}
   if(kind==='runtime'){code=['print(1)','result = 1 / 0','print(2)'];step(0,'這一行先完成輸出。',{},['1']);step(1,'執行到除以零時中止；result 未完成指定，最後一行不會執行。',{},[],'ZeroDivisionError');}
   if(kind==='semantic'){code=['hours = 2','minutes = 30','total_minutes = hours + minutes','print(total_minutes)'];step(0,'目標是計算兩小時三十分的總分鐘數。',{hours:value(2)});step(1,'先保留另一個時間單位。',{minutes:value(30)});step(2,'語法合法但未把小時換成分鐘，計算目標不符。',{total_minutes:value(32)});step(3,'顯示 32；正確目標應為 2×60＋30＝150。沒有例外不代表邏輯正確。',{},['32']);}
  }else if(scene==='display'){
   code=['x = 2','x + 1','print(x + 1)'];step(0,'指定改變狀態，普通腳本不自動輸出指定結果。',{x:value(2)});step(1,'運算式求得 3，但普通腳本不自動顯示。');step(2,'明確呼叫 print()，才顯示 3。',{},['3']);
  }else throw Error('Unknown demonstration');
  return {scene,code:code.join('\n'),lines:code,steps};
 }
 return {build,display};
})();
const PythonTrace=(()=>{
 const scenes=[['binding','指定與重新綁定'],['division','Python 3 的兩種除法'],['strings','字串串接與重複'],['precedence','括號與連續次方'],['debugging','三種錯誤'],['display','求值與明確輸出']];
 function mount(host,initial='binding',allowed=null){
  if(!host)return;const offered=scenes.filter(([id])=>allowed===null||allowed.includes(id));if(!offered.length){host.textContent='本版本尚無可閱讀的逐步示範。';return;}let scene=offered.some(x=>x[0]===initial)?initial:offered[0][0],position=0,options={},trace;
  const E=Charts.esc;
  host.innerHTML=`<p class="subtle">改變範例參數，先預測再追蹤。此工具示範下列預設程式；可下載程式到 Spyder／VS Code 實際執行。</p><div class="controls"><label>示範 <select data-trace-scene>${offered.map(([id,label])=>`<option value="${id}" ${scene===id?'selected':''}>${label}</option>`).join('')}</select></label><div data-trace-options class="controls"></div></div><div class="trace-grid"><div><h4>Python 3 程式</h4><pre class="trace-code" data-trace-code></pre></div><div><h4>當下的名稱與值</h4><div data-trace-locals></div><h4>累積輸出</h4><pre class="trace-output" data-trace-output aria-label="累積輸出"></pre></div></div><div class="toolbar"><button data-trace-prev>上一步</button><button data-trace-next class="primary">下一步</button><button data-trace-reset>回到開始</button><button data-trace-download>下載這個 .py 範例</button><span class="save-state" data-trace-position></span></div><p class="trace-reason" data-trace-reason role="status" aria-live="polite"></p>`;
  const find=s=>host.querySelector(s);
  function parameters(){find('[data-trace-options]').innerHTML=scene==='binding'?'<label>單價 <input data-trace-param="price" type="number" min="0" max="1000" value="30"></label><label>數量 <input data-trace-param="count" type="number" min="0" max="20" value="2"></label>':scene==='division'?'<label>分鐘 <input data-trace-param="minutes" type="number" min="0" max="180" value="59"></label>':scene==='strings'?'<label>稱呼 <select data-trace-param="name"><option>小林</option><option>同學</option><option>朋友</option></select></label><label>重複次數 <input data-trace-param="repeat" type="number" min="0" max="5" value="3"></label>':scene==='debugging'?'<label>錯誤類型 <select data-trace-param="kind"><option value="runtime">執行時錯誤</option><option value="syntax">語法錯誤</option><option value="semantic">語意錯誤</option></select></label>':'';options={};}
  function restart(){host.querySelectorAll('[data-trace-param]').forEach(el=>{if(el.type==='number'){const n=Number(el.value);el.value=String(Math.max(Number(el.min),Math.min(Number(el.max),Number.isFinite(n)?Math.round(n):Number(el.min))));}options[el.dataset.traceParam]=el.value;});trace=TraceEngine.build(scene,options);position=0;show();}
  function show(){const step=position?trace.steps[position-1]:null;find('[data-trace-code]').innerHTML=trace.lines.map((s,i)=>`<span class="trace-line ${step?.line===i?'current':''}"><span class="trace-line-no">${i+1}</span>${E(s)}</span>`).join('');find('[data-trace-locals]').innerHTML=step&&Object.keys(step.locals).length?'<table class="trace-state"><thead><tr><th>名稱</th><th>型別</th><th>值</th></tr></thead><tbody>'+Object.entries(step.locals).map(([k,v])=>`<tr><td>${E(k)}</td><td>${v.type}</td><td>${E(TraceEngine.display(v))}</td></tr>`).join('')+'</tbody></table>':'<p class="subtle">尚未建立名稱。</p>';find('[data-trace-output]').textContent=step?.output.length?step.output.join('\n')+'\n':'（尚無輸出）';find('[data-trace-position]').textContent=`${position} / ${trace.steps.length} 步`;find('[data-trace-reason]').textContent=step?(step.error?step.error+'：':'')+step.reason:'先猜下一步會發生什麼，再按「下一步」。';find('[data-trace-prev]').disabled=position===0;find('[data-trace-next]').disabled=position===trace.steps.length;}
  find('[data-trace-scene]').onchange=e=>{scene=e.target.value;parameters();restart();};find('[data-trace-options]').onchange=restart;find('[data-trace-next]').onclick=()=>{position=Math.min(position+1,trace.steps.length);show();};find('[data-trace-prev]').onclick=()=>{position=Math.max(position-1,0);show();};find('[data-trace-reset]').onclick=()=>{position=0;show();};find('[data-trace-download]').onclick=()=>{const a=document.createElement('a'),url=URL.createObjectURL(new Blob(['# Project original Python 3 example\n'+trace.code+'\n'],{type:'text/x-python;charset=utf-8'}));a.href=url;a.download='python-'+scene+'.py';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);};parameters();restart();
 }
 return {mount};
})();
if(typeof module!=='undefined')module.exports={TraceEngine};
