// Film 11: the scanner's own code review (agent-code.ts) and its own findings (agent-findings.ts) on a small bakery agent.
import { analyzeCode } from "/home/claude/scanb/src/lib/scanner/agent-code";
import { buildAgentFindings } from "/home/claude/scanb/src/lib/scanner/agent-findings";
import { scoreFor } from "/home/claude/scanb/src/lib/scanner/types";
const code=(gate:boolean)=>`import { generateText, tool } from "ai";
import { z } from "zod";
import { db } from "@/lib/db";

const orderStock = tool({
  description: "Order stock from the supplier",
  inputSchema: z.object({ item: z.string(), boxes: z.number().int() }).strict(),
  execute: async (args) => ${gate?'propose("order", args), // pending_approval':'supplier.order(args),'}
});

const tellCustomers = tool({
  description: "Write to all customers",
  inputSchema: z.object({ text: z.string().max(400) }).strict(),
  execute: async (args) => ${gate?'propose("email", args), // pending_approval':'resend.emails.send({ to: customers, text: args.text }),'}
});
${gate?'\n// runs only after the owner taps Yes\nexport const onApprove = (a) => resend.emails.send(a);\n':''}
export async function nightShift(task: string) {
  return generateText({
    model, prompt: task, tools: { orderStock, tellCustomers },
    onStepFinish: ({ toolCalls }) => db.from("tool_call_log").insert(toolCalls),
  });
}
`;
const A:any={tools:"yes",untrusted:"no",private:"yes",external:"yes",allowlist:"yes",validate:"yes",logging:"yes"};
const run=(g:boolean)=>{const r=buildAgentFindings({answers:{...A,...(g?{approval:"yes"}:{})},review:analyzeCode(code(g)),probes:null,plan:"pro"} as any);return {...r,score:scoreFor(r.findings)}};
console.log(JSON.stringify({bad:run(false),ok:run(true)},null,1));
