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
    "post_v1_feedback": require("./creates/post_v1_feedback"),
    "post_v1_queues": require("./creates/post_v1_queues"),
    "post_v1_signup": require("./creates/post_v1_signup"),
    "post_v1_signup_declined": require("./creates/post_v1_signup_declined"),
  },
};
