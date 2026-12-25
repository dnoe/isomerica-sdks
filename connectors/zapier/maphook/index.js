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
    "post_v1_demo_infer": require("./creates/post_v1_demo_infer"),
    "post_v1_playground_evaluate": require("./creates/post_v1_playground_evaluate"),
    "post_v1_routes": require("./creates/post_v1_routes"),
    "post_v1_sftp_inboxes": require("./creates/post_v1_sftp_inboxes"),
  },
};
