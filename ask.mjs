import {retrieve} from "./retrieval.mjs";
const question = process.argv.slice(2).join(" ");
const evidence = retrieve(question);
if (evidence) console.log(evidence.body + "\nSource: Fictional Pilot Guide, page " + evidence.page);
else console.log("No supported source passage.");
