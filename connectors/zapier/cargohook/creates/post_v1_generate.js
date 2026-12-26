module.exports = {
  key: "post_v1_generate",
  noun: "Request",
  display: {
    label: "Generate 69-char wrapped Cargo-IMP from Canonical JSON",
    description: "Generate 69-char wrapped Cargo-IMP from Canonical JSON",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.cargohook.dev/v1/generate",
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
