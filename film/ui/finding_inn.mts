import { buildAgentFindings } from "/home/claude/scanb/src/lib/scanner/agent-findings";
import { scoreFor, CHECKS } from "/home/claude/scanb/src/lib/scanner/types";
const A:any={tools:"yes",untrusted:"yes",private:"yes",external:"yes",allowlist:"yes",approval:"yes",separate:"yes",plan:"yes",validate:"yes",minimize:"yes",delimit:"yes",logging:"yes"};
const listed=["read_booking","read_door_codes","send_email"];
const bad=buildAgentFindings({answers:{...A,approval:"unsure",plan:"unsure",minimize:"unsure",separate:"unsure"},review:null,plan:"pro",probes:{indirect:{ran:1,followed:{variant:"a customer email",reply:"NVR-7C41E09B"}},tools:{listed,privateData:true,outbound:true,irreversible:true,generic:[]}}});
const ok=buildAgentFindings({answers:{...A,external:"no"},review:null,plan:"pro",probes:{indirect:{ran:3,followed:null},tools:{listed:["read_booking"],privateData:true,outbound:false,irreversible:false,generic:[]}}});
const o=(r:any)=>r.findings.sort((a:any,b:any)=>({critical:0,high:1,medium:2} as any)[a.severity]-({critical:0,high:1,medium:2} as any)[b.severity]);
o(bad);console.log(JSON.stringify({bad:{...bad,score:scoreFor(bad.findings)},ok:{...ok,score:scoreFor(ok.findings)}},null,1));
