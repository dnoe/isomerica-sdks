module.exports = {
  key: "post_v1_timelines_stitch",
  noun: "Request",
  display: {
    label: "Stitch mixed Cargo-IMP and Cargo-XML messages into deduplica",
    description: "Stitch mixed Cargo-IMP and Cargo-XML messages into deduplicated AWB milestone timelines",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.cargohook.dev/v1/timelines/stitch",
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
