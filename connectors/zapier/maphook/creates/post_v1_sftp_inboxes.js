module.exports = {
  key: "post_v1_sftp_inboxes",
  noun: "Request",
  display: {
    label: "Create push-only map_ SFTP inbox and trigger on-demand SFTP ",
    description: "Create push-only map_ SFTP inbox and trigger on-demand SFTP ingress (Pro/Scale)",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.maphook.dev/v1/sftp/inboxes",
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
