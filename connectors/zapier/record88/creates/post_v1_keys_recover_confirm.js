module.exports = {
  key: "post_v1_keys_recover_confirm",
  noun: "Request",
  display: {
    label: "Confirm lost API key recovery token and rotate active keys",
    description: "Confirm lost API key recovery token and rotate active keys",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://record88.dev/v1/keys/recover/confirm",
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
