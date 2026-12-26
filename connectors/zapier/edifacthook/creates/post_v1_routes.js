module.exports = {
  key: "post_v1_routes",
  noun: "Request",
  display: {
    label: "Create an SSRF-validated @in.edifacthook.dev SMTP-to-webhook",
    description: "Create an SSRF-validated @in.edifacthook.dev SMTP-to-webhook route",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.edifacthook.dev/v1/routes",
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
