import { ProductHuntClient } from "../src/index.js";

const client = new ProductHuntClient({ apiKey: "test-key" });
void client.category({"slug": "sample"});
void client.request("producthunt-category", {"slug": "sample"});
const streamResponse: Promise<Response> = client.request("producthunt-category", {"slug": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("producthunt-category", {"slug": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.category({"slug": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("producthunt-category", {"slug": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("producthunt-category", {"slug": "sample"}, { responseType: "text" });
void rawText;


void client.leaderboard();
void client.request("producthunt-leaderboard");
// @ts-expect-error The selected operation requires its documented params.
void client.category();
