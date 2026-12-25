module.exports = {
  key: "post_v1_ack",
  noun: "Request",
  display: {
    label: "Synthesize standalone CONTRL or APERAK acknowledgment (0 bil",
    description: "Synthesize standalone CONTRL or APERAK acknowledgment (0 billable units)",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.edifacthook.dev/v1/ack",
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
