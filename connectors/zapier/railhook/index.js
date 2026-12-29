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
    "parse_rail": require("./creates/parse_rail"),
    "decode_aeitag_post": require("./creates/decode_aeitag_post"),
    "validate_evnpost": require("./creates/validate_evnpost"),
    "analyze_clmdemurrage": require("./creates/analyze_clmdemurrage"),
    "redact_rail_payload": require("./creates/redact_rail_payload"),
  },
};
