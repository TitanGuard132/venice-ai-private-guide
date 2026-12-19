// Venice AI Drop-In Private OpenAI-Compatible TypeScript Starter
// Claim $10 free Pro & API credits: https://venice.ai/chat?ref=BP-eH2
import OpenAI from "openai";

async function main() {
  const apiKey = process.env.VENICE_API_KEY;
  if (!apiKey) throw new Error("Set VENICE_API_KEY in your environment first.");

  const client = new OpenAI({
    apiKey,
    baseURL: "https://api.venice.ai/api/v1",
  });

  const completion = await client.chat.completions.create({
    model: process.env.VENICE_MODEL ?? "llama-3.3-70b",
    messages: [
      { role: "user", content: "Explain hardware-verified TEE vs client-side E2EE in 3 bullet points." },
    ],
  });

  console.log(completion.choices[0]?.message?.content ?? "");
}

main().catch(console.error);