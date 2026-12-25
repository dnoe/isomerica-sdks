module.exports = {
  key: "post_v1_compile",
  noun: "Request",
  display: {
    label: "Compile and self-audit an outbound ISO 20022 pain.001, Bank ",
    description: "Compile and self-audit an outbound ISO 20022 pain.001, Bank Positive Pay, or NACHA ACH wire file",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://record88.dev/v1/compile",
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
