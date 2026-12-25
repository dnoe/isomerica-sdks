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
    "post_v1_decode": require("./creates/post_v1_decode"),
    "post_v1_demo_inspect": require("./creates/post_v1_demo_inspect"),
    "post_v1_devices": require("./creates/post_v1_devices"),
    "post_v1_geofences": require("./creates/post_v1_geofences"),
    "post_v1_geofences_evaluate": require("./creates/post_v1_geofences_evaluate"),
  },
};
