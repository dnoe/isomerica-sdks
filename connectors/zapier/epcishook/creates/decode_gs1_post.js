module.exports = {
  key: "decode_gs1_post",
  noun: "EpcisHook",
  display: {
    label: "Decode GS1 identifier or barcode via POST body",
    description: "Decode GS1 identifier or barcode via POST body",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.epcishook.dev/v1/decode",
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
