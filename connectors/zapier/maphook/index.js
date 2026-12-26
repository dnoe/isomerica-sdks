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
    "post_v1_routes": require("./creates/post_v1_routes"),
    "post_v1_sftp_inboxes": require("./creates/post_v1_sftp_inboxes"),
    "post_v1_sftp_pull_sources": require("./creates/post_v1_sftp_pull_sources"),
    "post_v1_sftp_pull_sources_probe_hostkey": require("./creates/post_v1_sftp_pull_sources_probe_hostkey"),
    "post_v1_sftp_push": require("./creates/post_v1_sftp_push"),
  },
};
