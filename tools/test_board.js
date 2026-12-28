// SPDX-License-Identifier: GPL-2.0-or-later
const assert = require('node:assert/strict');
const {parseIssue, matches} = require('../board/board.js');
const snapshot = require('../board/snapshot.json');
assert.equal(snapshot.length, new Set(snapshot.map(i=>i.number)).size);
for (const number of [20,21,22]) assert(snapshot.some(i=>i.number===number));
const fixture = {number:20,title:'FM reception',state:'open',
    labels:['priority: critical','area: radio','status: in progress'].map(name=>({name}))};
const issue = parseIssue(fixture);
assert.equal(issue.stage,'In progress');
assert(matches(issue,'#20','radio','Critical'));
assert(matches(issue,'fm RECEPTION','',''));
assert(!matches(issue,'','boot',''));
assert(!matches(issue,'','','High'));
assert.equal(parseIssue({...fixture,state:'closed'}).stage,'Closed');
assert.equal(parseIssue({...fixture,labels:[]}).stage,'Triage');
assert.throws(()=>parseIssue({...fixture,number:'bad'}));
console.log('PASS milestone snapshot, status, priority, area and search');
