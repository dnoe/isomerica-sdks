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
    "post_v1_convert": require("./creates/post_v1_convert"),
    "post_v1_demo_inspect": require("./creates/post_v1_demo_inspect"),
    "post_v1_generate": require("./creates/post_v1_generate"),
    "post_v1_ocg_rulesets": require("./creates/post_v1_ocg_rulesets"),
    "post_v1_parse": require("./creates/post_v1_parse"),
  },
};
