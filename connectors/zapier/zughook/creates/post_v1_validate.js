module.exports = {
  key: "post_v1_validate",
  noun: "Request",
  display: {
    label: "Validate inbound ZUGFeRD PDF/A-3 or XRechnung UBL/CII XML vi",
    description: "Validate inbound ZUGFeRD PDF/A-3 or XRechnung UBL/CII XML via KoSIT 1.6.3 and Mustang PDF/A-3",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://zughook.dev/v1/validate",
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
