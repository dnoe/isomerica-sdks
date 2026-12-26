module.exports = {
  key: "post_v1_parse",
  noun: "Request",
  display: {
    label: "Parse Cargo-IMP (FWB, FHL, FSU, FFM, FFR, MVT, LDM, FNA, FMA",
    description: "Parse Cargo-IMP (FWB, FHL, FSU, FFM, FFR, MVT, LDM, FNA, FMA) or inbound Cargo-XML (XFWB, XFHL, XFZB, XFSU) to Domain JSON",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.cargohook.dev/v1/parse",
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
