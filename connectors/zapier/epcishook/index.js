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
    "parse_epcis": require("./creates/parse_epcis"),
    "convert_epcis": require("./creates/convert_epcis"),
    "decode_gs1_post": require("./creates/decode_gs1_post"),
    "create_route": require("./creates/create_route"),
    "verify_receipt": require("./creates/verify_receipt"),
  },
};
