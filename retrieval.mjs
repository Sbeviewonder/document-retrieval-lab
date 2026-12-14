const passages = [
  {page:1, title:"Pilot intake and access", body:"The fictional Cedar Bridge office accepts pilot requests through its intake form. The operations lead reviews each request before creating a workspace. Use synthetic files in the pilot.", keys:["request","requests","intake","form","apply","access","workspace","review","reviews","pilot"]},
  {page:2, title:"Retention and cleanup", body:"Synthetic pilot uploads are retained for 14 days. The workspace owner reviews the cleanup log each Friday. For early deletion, the operations lead submits a cleanup request.", keys:["retain","retained","retention","delete","deletion","cleanup","uploads","upload","files","days","long"]},
  {page:3, title:"Human review before an external send", body:"A designated human reviewer approves every outward-facing message. The reviewer verifies names and attachments, then records the approval in the pilot log.", keys:["approves","approve","approval","human","reviewer","external","send","outward","messages","message","facing"]}
];
const stopwords = new Set("a an are be by can do does for how i in is it of on or the to we what when where who why with you and".split(" "));

function retrieve(question) {
  const query = [...new Set((question.toLowerCase().match(/[a-z0-9]+/g) || []).filter(term => !stopwords.has(term)))];
  const results = passages.map(passage => ({
    passage,
    matches:query.filter(term => passage.keys.includes(term)).length
  })).sort((a,b) => b.matches-a.matches);
  const best = results[0];
  return query.length >= 2 && best.matches >= 2 && best.matches/query.length >= 0.6 && best.matches > results[1].matches
    ? best.passage : null;
}

export { retrieve };
