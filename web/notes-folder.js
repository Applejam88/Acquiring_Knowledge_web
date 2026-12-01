/* User-selected directory; access only the fixed JSON file, never enumerate files. */
const NotesFolder=(()=>{
 'use strict';
 const FILE='learning-wiki-notes.json';
 function create(io){
  let directory=null,baseline=null,busy=false;
  async function contents(dir){
   let handle;try{handle=await dir.getFileHandle(FILE);}catch(e){if(e.name==='NotFoundError')return null;throw e;}
   const file=await handle.getFile();if(file.size>NotesJSON.FILE_LIMIT)throw Error('筆記 JSON 超過 32 MB，未讀寫。');
   return file.text();
  }
  function parse(text){return text===null||!text.trim()?{notes:Object.create(null),ignored:[]}:io.parseJSON(text);}
  async function connect(picker){
   if(busy)throw Error('正在處理筆記檔，請稍候。');busy=true;
   try{const chosen=await picker({id:'learning-wiki-notes',mode:'readwrite'}),text=await contents(chosen),parsed=parse(text);directory=chosen;baseline=text;return {...parsed,exists:text!==null&&!!text.trim()};}finally{busy=false;}
  }
  async function read(){
   if(!directory)throw Error('請先連接 private/notes 筆記資料夾。');
   if(busy)throw Error('正在處理筆記檔，請稍候。');busy=true;
   try{const text=await contents(directory),parsed=parse(text);baseline=text;return {...parsed,exists:text!==null&&!!text.trim()};}finally{busy=false;}
  }
  async function write(payload){
   if(!directory)throw Error('請先連接 private/notes 筆記資料夾。');
   if(busy)throw Error('正在處理筆記檔，請稍候。');busy=true;let writable;
   try{
    const text=JSON.stringify(payload,null,2)+'\n';if(new Blob([text]).size>NotesJSON.FILE_LIMIT)throw Error('筆記 JSON 超過 32 MB，未寫入。');
    io.parseJSON(text);
    const current=await contents(directory);if(current!==baseline)throw Error('資料夾中的 JSON 已被其他視窗或程式變更；請先重新讀取並選擇版本，未覆寫。');
    if(parse(current).ignored.length)throw Error('JSON 含本版無法辨識的小節，為保留內容未覆寫；請另選空的筆記資料夾。');
    const existing=parse(current).notes,proposed=io.parseJSON(text).notes;
    for(const id of Object.keys(existing))if(!Object.hasOwn(proposed,id))throw Error('畫面缺少檔案中的筆記，請先重新讀取，未覆寫。');
    const handle=await directory.getFileHandle(FILE,{create:true});
    writable=await handle.createWritable();await writable.write(text);await writable.close();writable=null;
    const verified=await contents(directory);if(verified!==text)throw Error('寫入後重新讀取的內容不一致；瀏覽器暫存保留，請確認磁碟檔案。');
    const parsed=io.parseJSON(verified);baseline=verified;return parsed;
   }catch(e){if(writable)try{await writable.abort();}catch{}throw e;}finally{busy=false;}
  }
  return {connect,read,write,get connected(){return !!directory;}};
 }
 return {FILE,create};
})();
if(typeof module!=='undefined'&&module.exports)module.exports=NotesFolder;
