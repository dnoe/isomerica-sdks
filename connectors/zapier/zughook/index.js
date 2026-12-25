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
    "post_v1_export_datev": require("./creates/post_v1_export_datev"),
    "post_v1_parse": require("./creates/post_v1_parse"),
    "post_v1_receipts_issue": require("./creates/post_v1_receipts_issue"),
    "post_v1_receipts_verify": require("./creates/post_v1_receipts_verify"),
    "post_v1_render": require("./creates/post_v1_render"),
  },
};
