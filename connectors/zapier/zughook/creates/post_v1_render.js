module.exports = {
  key: "post_v1_render",
  noun: "Request",
  display: {
    label: "Render ZUGFeRD 2.5.2 PDF/A-3b or XRechnung 3.0.2 XML from a ",
    description: "Render ZUGFeRD 2.5.2 PDF/A-3b or XRechnung 3.0.2 XML from a Stripe invoice payload",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://zughook.dev/v1/render",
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
