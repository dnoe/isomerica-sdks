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
    "create_charger": require("./creates/create_charger"),
    "demo_inspect": require("./creates/demo_inspect"),
    "demo_verify_ocmf": require("./creates/demo_verify_ocmf"),
    "create_load_group": require("./creates/create_load_group"),
    "normalize_frame": require("./creates/normalize_frame"),
  },
};
