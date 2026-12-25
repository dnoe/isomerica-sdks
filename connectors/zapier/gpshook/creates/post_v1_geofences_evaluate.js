module.exports = {
  key: "post_v1_geofences_evaluate",
  noun: "Request",
  display: {
    label: "Evaluate geofence enter/exit transitions and ignition-to-ign",
    description: "Evaluate geofence enter/exit transitions and ignition-to-ignition trip rollups on a batch of telemetry events",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.gpshook.dev/v1/geofences/evaluate",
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
