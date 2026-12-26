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
    "parse_schedule": require("./creates/parse_schedule"),
    "validate_schedule": require("./creates/validate_schedule"),
    "diff_schedules": require("./creates/diff_schedules"),
    "convert_schedule": require("./creates/convert_schedule"),
    "sanitize_xer": require("./creates/sanitize_xer"),
  },
};
