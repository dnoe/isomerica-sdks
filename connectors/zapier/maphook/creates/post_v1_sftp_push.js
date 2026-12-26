module.exports = {
  key: "post_v1_sftp_push",
  noun: "Request",
  display: {
    label: "Deliver an outbound file via Managed SFTP Push (static egres",
    description: "Deliver an outbound file via Managed SFTP Push (static egress IPv4 136.108.205.89)",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.maphook.dev/v1/sftp/push",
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
