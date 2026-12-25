module.exports = {
  key: "post_v1_export_datev",
  noun: "Request",
  display: {
    label: "Export DATEV EXTF v700 CSV and XML-Schnittstelle online v6.0",
    description: "Export DATEV EXTF v700 CSV and XML-Schnittstelle online v6.0 for an authenticated tenant",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://zughook.dev/v1/export/datev",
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
