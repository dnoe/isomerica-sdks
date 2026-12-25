module.exports = {
  key: "normalize_frame",
  noun: "Request",
  display: {
    label: "Stateless OCPP 1.6-J / 2.0.1 frame normalization and trace l",
    description: "Stateless OCPP 1.6-J / 2.0.1 frame normalization and trace linting",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.ocpphook.dev/v1/normalize",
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
