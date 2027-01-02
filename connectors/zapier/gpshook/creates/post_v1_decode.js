module.exports = {
  key: "post_v1_decode",
  noun: "GpsHook",
  display: {
    label: "Stateless hex/binary/ASCII decode",
    description: "Stateless hex/binary/ASCII decode to gpshook.telemetry/v1 or GeoJSON",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.gpshook.dev/v1/decode",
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
