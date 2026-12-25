module.exports = {
  key: "post_v1_parse",
  noun: "Request",
  display: {
    label: "Parse raw UN/EDIFACT into domain JSON (or DCSA JSON) + optio",
    description: "Parse raw UN/EDIFACT into domain JSON (or DCSA JSON) + optional CONTRL/APERAK Ack",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.edifacthook.dev/v1/parse",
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
