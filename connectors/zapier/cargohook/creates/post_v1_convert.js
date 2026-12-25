module.exports = {
  key: "post_v1_convert",
  noun: "Request",
  display: {
    label: "Convert between Cargo-IMP, Cargo-XML (XFWB/XFHL/XFSU), ONE R",
    description: "Convert between Cargo-IMP, Cargo-XML (XFWB/XFHL/XFSU), ONE Record JSON-LD, and Domain JSON",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.cargohook.dev/v1/convert",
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
