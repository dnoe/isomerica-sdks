module.exports = {
  key: "post_v1_parse",
  noun: "Request",
  display: {
    label: "Parse raw X12 interchange into domain-normalized JSON + opti",
    description: "Parse raw X12 interchange into domain-normalized JSON + optional 997/999 Ack",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.x12hook.dev/v1/parse",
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
