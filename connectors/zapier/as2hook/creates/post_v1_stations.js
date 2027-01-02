module.exports = {
  key: "post_v1_stations",
  noun: "AS2Hook",
  display: {
    label: "Create AS2 station with KMS-wrapped RSA-2048 key",
    description: "Create AS2 station with KMS-wrapped RSA-2048 key",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.as2hook.dev/v1/stations",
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
