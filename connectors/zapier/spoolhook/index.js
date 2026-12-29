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
    "post_v1_queues": require("./creates/post_v1_queues"),
    "post_v1_receipts_verify": require("./creates/post_v1_receipts_verify"),
  },
};
