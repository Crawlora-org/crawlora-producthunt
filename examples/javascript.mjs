import { ProductHuntClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new ProductHuntClient({ apiKey });

  const search = await client.search({ query: "Notion", type: "product" });
  console.log("search", search);
  const category = await client.category({ slug: "productivity" });
  console.log("category", category);
