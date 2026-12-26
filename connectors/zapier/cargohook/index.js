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
    "post_v1_parse": require("./creates/post_v1_parse"),
    "post_v1_audit": require("./creates/post_v1_audit"),
    "post_v1_convert": require("./creates/post_v1_convert"),
    "post_v1_generate": require("./creates/post_v1_generate"),
    "post_v1_timelines_stitch": require("./creates/post_v1_timelines_stitch"),
  },
};
