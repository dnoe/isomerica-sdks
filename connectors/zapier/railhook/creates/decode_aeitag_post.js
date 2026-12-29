module.exports = {
  key: "decode_aeitag_post",
  noun: "Request",
  display: {
    label: "Decode 128-bit (32 hex) AAR S-918 passive RFID tag via body",
    description: "Decode 128-bit (32 hex) AAR S-918 passive RFID tag via body",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.railhook.dev/v1/aei/decode",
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
