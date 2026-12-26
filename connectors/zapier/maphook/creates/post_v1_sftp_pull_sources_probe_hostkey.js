module.exports = {
  key: "post_v1_sftp_pull_sources_probe_hostkey",
  noun: "Request",
  display: {
    label: "Probe and fetch SSH host-key fingerprints for Managed SFTP P",
    description: "Probe and fetch SSH host-key fingerprints for Managed SFTP Pull pinning",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.maphook.dev/v1/sftp/pull-sources/probe-hostkey",
        method: "POST",
        headers: {
          Authorization: `Bearer ${bundle.authData.apiKey}`,
          "Content-Type": "application/json",
        },
        body: bundle.inputData.payload_json ? JSON.parse(bundle.inputData.payload_json) : undefined,
      });
      return res.data;
    },
    sample: { ok: true },
  },
};
