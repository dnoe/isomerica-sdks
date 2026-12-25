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
    "convert_schedule": require("./creates/convert_schedule"),
    "demo_diff": require("./creates/demo_diff"),
    "demo_inspect": require("./creates/demo_inspect"),
    "diff_schedules": require("./creates/diff_schedules"),
    "generate_schedule": require("./creates/generate_schedule"),
  },
};
