import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class ProductHuntClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-producthunt-js/0.1.0" });
    this["category"] = (...args) => this.request("producthunt-category", ...args);
    this["categoryProducts"] = (...args) => this.request("producthunt-category-products", ...args);
    this["leaderboard"] = (...args) => this.request("producthunt-leaderboard", ...args);
    this["product"] = (...args) => this.request("producthunt-product", ...args);
    this["about"] = (...args) => this.request("producthunt-about", ...args);
    this["alternatives"] = (...args) => this.request("producthunt-alternatives", ...args);
    this["customers"] = (...args) => this.request("producthunt-customers", ...args);
    this["launches"] = (...args) => this.request("producthunt-launches", ...args);
    this["makers"] = (...args) => this.request("producthunt-makers", ...args);
    this["reviews"] = (...args) => this.request("producthunt-reviews", ...args);
    this["search"] = (...args) => this.request("producthunt-search", ...args);
  }
}

export { ProductHuntClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default ProductHuntClient;
