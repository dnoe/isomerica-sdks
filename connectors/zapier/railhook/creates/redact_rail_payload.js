module.exports = {
  key: "redact_rail_payload",
  noun: "Request",
  display: {
    label: "Authenticated byte-preserving shipper/consignee/city/rate PI",
    description: "Authenticated byte-preserving shipper/consignee/city/rate PII redaction (1 unit)",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.railhook.dev/v1/redact",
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
