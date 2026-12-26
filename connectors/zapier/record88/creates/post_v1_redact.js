module.exports = {
  key: "post_v1_redact",
  noun: "Request",
  display: {
    label: "Checksum- & Mod-97-preserving deterministic PII redaction",
    description: "Checksum- & Mod-97-preserving deterministic PII redaction",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://record88.dev/v1/redact",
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
