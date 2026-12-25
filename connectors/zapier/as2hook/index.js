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
    "post_v1_loopback_sessions": require("./creates/post_v1_loopback_sessions"),
    "post_v1_loopback_shares": require("./creates/post_v1_loopback_shares"),
    "post_v1_receipts_issue": require("./creates/post_v1_receipts_issue"),
    "post_v1_receipts_verify": require("./creates/post_v1_receipts_verify"),
    "post_v1_stations": require("./creates/post_v1_stations"),
  },
};
