module.exports = {
  key: "sanitize_xer",
  noun: "Request",
  display: {
    label: "Strip %T POBS bloat and repair CP1252 mojibake in a Primaver",
    description: "Strip %T POBS bloat and repair CP1252 mojibake in a Primavera P6 .xer file",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.xerhook.dev/v1/sanitize",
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
