import test from "node:test";
import assert from "node:assert/strict";
import {readFile} from "node:fs/promises";
const code=await readFile(new URL("../assets/site/living-lab-core.js",import.meta.url),"utf8");
const core=await import("data:text/javascript;base64,"+Buffer.from(code).toString("base64"));
const data=JSON.parse(await readFile(new URL("../content/living-lab.json",import.meta.url),"utf8"));
const reg=JSON.parse(await readFile(new URL("../content/site-registry.json",import.meta.url),"utf8"));
const index=core.buildSearchIndex(data,reg);
test("Korean / mixed-case search and AND matching",()=>{
 assert(core.searchEntries(index,"chatgpt").length>0);
 assert(core.searchEntries(index,"Claude 실험").length>0);
 assert(core.searchEntries(index,"주간","lesson").some(e=>e.href.includes("weekly-data")));
 assert.equal(core.searchEntries(index,"존재하지않는단어").length,0);
 assert(core.searchEntries(index,"","project").length===data.projects.length);
 assert(core.searchEntries(index,"","lesson").every(e=>e.category==="lesson"));
});
test("Search indexes unique records",()=>{
 assert.equal(index.length,new Set(index.map(e=>e.category+e.href)).size);
 assert.equal(core.buildSearchIndex(data,{...reg,pages:[...reg.pages,...reg.pages]}).length,index.length);
});
test("Reject unsafe URLs and escape content",()=>{
 for(const url of ["javascript:alert(1)","data:text/html,test","//host/a","httpsx://host",""])assert.equal(core.safeHref(url),"index.html");
 for(const url of ["lesson.html?id=my-first-lab","downloads/weekly-data.md","#step-1","https://example.com/"])assert.equal(core.safeHref(url),url);
 assert.equal(core.escapeHTML('<img onerror="alert(1)">'),"&lt;img onerror=&quot;alert(1)&quot;&gt;");
});
test("Progress recovers from malformed, old and hostile local storage",()=>{
 for(const raw of [null,"invalid",'{}','"false"'])assert.deepEqual(core.parseProgress(raw,3),[false,false,false]);
 assert.deepEqual(core.parseProgress('[true,false,"true",true,true]',4),[true,false,false,true]);
 assert.deepEqual(core.parseProgress('[true]',3),[true,false,false]);
 assert.notEqual(core.progressKey("a"),core.progressKey("b"));
});
test("Invalid query identifiers cannot select an arbitrary record",()=>{
 assert.equal(core.byId(data.lessons,"<script>"),null);
 assert.equal(core.byId(data.lessons,null),null);
 assert.equal(core.byId(data.lessons,"weekly-data").id,"weekly-data");
});

