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
    "normalize_frame": require("./creates/normalize_frame"),
    "verify_ocmf": require("./creates/verify_ocmf"),
    "create_charger": require("./creates/create_charger"),
    "create_load_group": require("./creates/create_load_group"),
    "create_route": require("./creates/create_route"),
  },
};
