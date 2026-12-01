/* Notes-only JSON backups. No directory access, file overwrite, network, or evaluation. */
const NotesJSON=(()=>{
 'use strict';
 const FORMAT='learning-wiki-notes',VERSION=2,MAX=50000,FILE_LIMIT=32*1024*1024;
 function fail(message){throw Error(message);}
 function fields(n){
  if(!n||typeof n!=='object'||Array.isArray(n))fail('筆記欄位格式不符。');
  const result={understanding:n.understanding??'',questions:n.questions??'',updated:n.updated??''};
  if(typeof result.understanding!=='string'||typeof result.questions!=='string'||typeof result.updated!=='string'||result.understanding.length>MAX||result.questions.length>MAX||result.updated.length>50)fail('筆記欄位須為文字，每欄最多 50,000 字。');
  return result;
 }
 const same=(a,b)=>(a?.understanding||'')===(b?.understanding||'')&&(a?.questions||'')===(b?.questions||'');
 const hasContent=n=>!!(n?.understanding||n?.questions);
 function create(lessons){
  const catalog=new Map(lessons.map(l=>[l.id,l]));
  for(const l of lessons)if(!/^[a-z][a-z0-9-]*$/.test(l.id)||!/^[a-z][a-z0-9-]*$/.test(l.book))fail('Invalid note identifier');
  function exportNotes(notes,stamp=new Date().toISOString()){
   const rows=[];
   for(const l of lessons)if(Object.hasOwn(notes,l.id))rows.push({book:l.book,lesson:l.id,...fields(notes[l.id])});
   return {format:FORMAT,version:VERSION,exported_at:stamp,notes:rows};
  }
  function parseJSON(text){
   if(typeof text!=='string'||text.length>FILE_LIMIT)fail('筆記檔超過 32 MB 或不是文字。');
   let data;try{data=JSON.parse(text.replace(/^\uFEFF/,''));}catch{fail('這不是有效 JSON，原有筆記未變更。');}
   let rows;
   if(data?.format===FORMAT&&data.version===VERSION&&Array.isArray(data.notes))rows=data.notes;
   else if(data?.version===1&&data.notes&&typeof data.notes==='object'&&!Array.isArray(data.notes))rows=Object.entries(data.notes).map(([id,n])=>({...n,lesson:id}));
   else fail('不是支援的學習 Wiki 筆記備份。');
   if(rows.length>10000)fail('筆記筆數過多。');
   const notes=Object.create(null),ignored=[],seen=new Set();
   for(const row of rows){
    if(!row||typeof row.lesson!=='string'||seen.has(row.lesson))fail('筆記缺少小節 ID 或包含重複小節。');seen.add(row.lesson);
    const l=catalog.get(row.lesson);if(!l){ignored.push(row.lesson);continue;}
    if(row.book!==undefined&&row.book!==l.book)fail('書籍與小節不符：'+row.lesson);
    notes[l.id]=fields(row);
   }
   return {notes,ignored};
  }
  function parseMarkdown(text){
   if(!text||!text.trim())return {notes:Object.create(null),ignored:[],empty:true};
   if(text.length>FILE_LIMIT)fail('Markdown 超過 32 MB。');
   const m=/^\uFEFF?---\r?\n([^\r\n]+)\r?\n---\r?\n/.exec(text);
   // A BOM is optional; it is not part of the original note format.
   const header=m||/^---\r?\n([^\r\n]+)\r?\n---\r?\n/.exec(text);
   if(!header)fail('這不是舊版工具產生的 Markdown 筆記，未載入。');
   let meta;try{meta=JSON.parse(header[1]);}catch{fail('舊筆記標頭無法解析。');}
   if(meta.format!=='learning-wiki-note-v1'||typeof meta.lesson!=='string')fail('不支援此 Markdown 格式。');
   const l=catalog.get(meta.lesson);if(!l)return {notes:Object.create(null),ignored:[meta.lesson]};
   if(meta.book!==l.book)fail('Markdown 的書籍與小節不符。');
   const start='<!-- learning-wiki:understanding -->',split='<!-- learning-wiki:questions -->',end='<!-- learning-wiki:end -->';
   const a=text.indexOf(start,header[0].length),b=text.indexOf(split,a+start.length),c=text.indexOf(end,b+split.length);
   if(a<0||b<0||c<0||[start,split,end].some(t=>text.indexOf(t)!==text.lastIndexOf(t))||text.slice(c+end.length).trim())fail('舊筆記段落標記不完整，未載入。');
   if(!/^#[^\r\n]*\r?\n(?:\r?\n)*$/.test(text.slice(header[0].length,a)))fail('舊筆記段落外含額外文字，請保留原檔並另行整理。');
   const unwrap=s=>s.replace(/^\r?\n/,'').replace(/\r?\n$/,'');
   const n=fields({understanding:unwrap(text.slice(a+start.length,b)),questions:unwrap(text.slice(b+split.length,c)),updated:meta.updated});
   return {notes:Object.assign(Object.create(null),{[l.id]:n}),ignored:[]};
  }
  function merge(current,incoming){
   const notes=Object.assign(Object.create(null),current),conflicts=Object.create(null);let added=0;
   for(const [id,value] of Object.entries(incoming)){
    if(!catalog.has(id))fail('未知小節不能直接匯入。');const n=fields(value),old=current[id];
    if(hasContent(old)&&!same(old,n))conflicts[id]=n;
    else{notes[id]=n;added++;}
   }
   return {notes,conflicts,added};
  }
  return {exportNotes,parseJSON,parseMarkdown,merge};
 }
 return {create,fields,same,hasContent,FORMAT,VERSION,FILE_LIMIT};
})();
if(typeof module!=='undefined')module.exports=NotesJSON;
