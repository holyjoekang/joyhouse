"""Validate the 36 idea source mapping and browser backup boundary."""
from pathlib import Path
import json
import subprocess

root = Path(__file__).resolve().parents[1]
original = json.loads((root/'content/ideas.json').read_text(encoding='utf-8'))
register = json.loads((root/'content/validation.json').read_text(encoding='utf-8'))
assert len(register['ideas']) == len(original['ideas']) == 36
assert len({i['id'] for i in register['ideas']}) == 36
for old, new in zip(original['ideas'], register['ideas']):
    for key in ('id', 'stage', 'customers', 'problem'):
        assert old[key] == new[key], (old['id'], key)
    assert [(r['hypothesis'], r['experiment']) for r in new['risks']] == [tuple(r) for r in old['risks']]
    assert new['canvasHref'] == 'idea.html?id=' + old['id']
    assert new['image'] == f"assets/photos/{old['img']['hero']}.webp"
    assert new['evidenceStatus'] == '검증 자료 미등록'
    assert all(r['artifact'] and r['criterion'] for r in new['risks'])
script = r'''
const fs = require('fs');
const assert = require('assert');
(async()=>{
 const source=fs.readFileSync('assets/site/validation.js','utf8');
 const {validateBackup}=await import('data:text/javascript;base64,'+Buffer.from(source).toString('base64'));
 const ids=JSON.parse(fs.readFileSync('content/validation.json','utf8')).ideas.map(i=>i.id);
 const row={notes:'<script>alert(1)</script>',evidenceRef:'anonymous record',criterion:'predefined rule',decision:'revise',checks:[true,false,true,false],updatedAt:'2026-12-02T00:01:00.000Z'};
 const valid={schemaVersion:1,entries:Object.fromEntries(ids.map(id=>[id,row]))};
 const restored=validateBackup(JSON.parse(JSON.stringify(valid)),ids);
 assert.equal(Object.keys(restored).length,36);
 assert.equal(restored[ids[0]].notes,row.notes);
 assert.equal(Object.getPrototypeOf(restored),null);
 for(const bad of [null,[],{}, {schemaVersion:2,entries:{}},{schemaVersion:1,entries:[]},{schemaVersion:1,entries:{unknown:row}}, ...[
  {checks:[true]}, {checks:[1,false,false,false]}, {notes:1}, {notes:'x'.repeat(10001)}, {decision:'verified'}, {updatedAt:'not a date'}, {updatedAt:4}
 ].map(change=>({schemaVersion:1,entries:{[ids[0]]:{...row,...change}}})),JSON.parse('{"schemaVersion":1,"entries":{"__proto__":{}}}')]){
  assert.throws(()=>validateBackup(bad,ids));
 }
 const prototypePayload={schemaVersion:1,entries:{[ids[0]]:{...row,constructor:{polluted:true},extra:'ignored'}}};
 assert.equal(validateBackup(prototypePayload,ids)[ids[0]].extra,undefined);
 assert.equal({}.polluted,undefined);
 console.log('PASS: 36 records restore; malformed and prototype payloads rejected; safe field copy');
})().catch(e=>{console.error(e);process.exit(1)});
'''
subprocess.run(['node', '-e', script], cwd=root, check=True)
print('PASS: all 36 source mappings, image references, risk pairs, evidence labels')
