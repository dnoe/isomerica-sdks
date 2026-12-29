module.exports = {
  key: "parse_rail",
  noun: "Request",
  display: {
    label: "Auto-detect and parse CLM, AEI tag/consist, EVN, Rail X12, o",
    description: "Auto-detect and parse CLM, AEI tag/consist, EVN, Rail X12, or EU TEL TSI XML",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.railhook.dev/v1/parse",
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
