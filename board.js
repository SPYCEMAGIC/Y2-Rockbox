// SPDX-License-Identifier: GPL-2.0-or-later
'use strict';
const project = 'SPYCEMAGIC/Y2-Rockbox';
const stages = ['Triage', 'Ready', 'In progress', 'Verification', 'Closed'];
const priorities = ['Critical', 'High', 'Medium', 'Unrated'];
function parseIssue(i) {
    if (!Number.isSafeInteger(i.number) || typeof i.title !== 'string') throw Error();
    const labels = i.labels.map(l => l.name);
    const pick = (k, choices) => choices.find(x => labels.includes(k + ': ' + x.toLowerCase()));
    return {number:i.number, title:i.title,
        stage:i.state === 'closed' ? 'Closed' : pick('status', stages.slice(0,4)) || 'Triage',
        priority:pick('priority', priorities) || 'Unrated',
        area:labels.find(l => l.startsWith('area: '))?.slice(6) || 'other'};
}
function matches(i, query, area, priority) {
    return (!area || i.area === area) && (!priority || i.priority === priority)
        && ('#'+i.number+' '+i.title).toLowerCase().includes(query.trim().toLowerCase());
}
if (typeof module !== 'undefined') module.exports = {parseIssue, matches};
else start();
function start() {
    const el = id => document.getElementById(id);
    const node = (type, text, cls='') => {
        const item = document.createElement(type);
        item.textContent = text;
        item.className = cls;
        return item;
    };
    let issues = [], source = '';
    function render() {
        const shown = issues.filter(i => matches(i,el('query').value,el('area').value,el('priority').value));
        el('message').textContent = source+' · Showing '+shown.length+' of '+issues.length;
        const closed = issues.filter(i => i.stage === 'Closed').length;
        el('progress').textContent = (issues.length-closed)+' open · '+closed+' closed · '+
            issues.filter(i => i.priority === 'Critical' && i.stage !== 'Closed').length+' critical open';
        el('board').replaceChildren();
        for (const stage of stages) {
            const cards = shown.filter(i => i.stage === stage);
            const column = node('section','');
            const label = node('h2',stage);
            label.append(node('span',String(cards.length)));
            column.append(label);
            for (const i of cards) {
                const card = node('article',''), link = node('a','');
                link.href = 'https://github.com/'+project+'/issues/'+i.number;
                const meta = node('div','#'+i.number,'meta');
                meta.append(node('span',i.priority,i.priority.toLowerCase()));
                link.append(meta,node('strong',i.title),node('small',i.area));
                card.append(link);
                column.append(card);
            }
            el('board').append(column);
        }
    }
    async function load() {
        el('refresh').disabled = true;
        try {
            const data = [];
            for (let page=1;page<=10;page++) {
                const r = await fetch('https://api.github.com/repos/'+project+'/issues?milestone=1&state=all&per_page=100&page='+page,{credentials:'omit',signal:AbortSignal.timeout(10000)});
                if (!r.ok) throw Error();
                const rows = await r.json();
                data.push(...rows.filter(i=>!i.pull_request).map(parseIssue));
                if (rows.length < 100) break;
                if (page === 10) throw Error();
            }
            issues = data;
            source = 'GitHub · refreshed '+new Date().toLocaleTimeString();
        } catch {
            if (issues.length) source = 'Refresh failed · showing previous results';
            else {
                source = 'Offline snapshot · 28 Dec 2026 · check GitHub for updates';
                try { issues = await (await fetch('snapshot.json')).json(); }
                catch { el('message').textContent='Data unavailable. Open the GitHub milestone.'; el('progress').textContent='';return; }
            }
        } finally { el('refresh').disabled = false; }
        issues.sort((a,b)=>priorities.indexOf(a.priority)-priorities.indexOf(b.priority)||a.number-b.number);
        const previous = el('area').value;
        el('area').replaceChildren(new Option('All areas',''));
        for(const a of [...new Set(issues.map(i=>i.area))].sort()) el('area').add(new Option(a,a));
        if (issues.some(i=>i.area===previous)) el('area').value=previous;
        render();
    }
    for(const id of ['area','priority','query']) el(id).oninput=render;
    el('reset').onclick=()=>{ for(const id of ['area','priority','query']) el(id).value='';render(); };
    el('refresh').onclick=load;
    load();
}
