const authentication = require("./authentication");
const webhookTrigger = require("./triggers/webhook");

module.exports = {
  version: require("./package.json").version,
  platformVersion: require("zapier-platform-core").version,
  authentication,
  triggers: {
    [webhookTrigger.key]: webhookTrigger,
  },
  creates: {
    "post_v1_account_spend_controls": require("./creates/post_v1_account_spend_controls"),
    "post_v1_barriers": require("./creates/post_v1_barriers"),
    "post_v1_eval": require("./creates/post_v1_eval"),
    "post_v1_playground_evaluate": require("./creates/post_v1_playground_evaluate"),
    "post_v1_receipts_issue": require("./creates/post_v1_receipts_issue"),
  },
};
