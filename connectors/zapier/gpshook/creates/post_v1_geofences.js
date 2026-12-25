module.exports = {
  key: "post_v1_geofences",
  noun: "Request",
  display: {
    label: "Create a circle or polygon geofence using integer 1e-7 degre",
    description: "Create a circle or polygon geofence using integer 1e-7 degree coordinates (Fleet / Scale)",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.gpshook.dev/v1/geofences",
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
