module.exports = {
  key: "verify_ocmf",
  noun: "Request",
  display: {
    label: "Verify German Eichrecht OCMF ECDSA signed metering frame (pa",
    description: "Verify German Eichrecht OCMF ECDSA signed metering frame (paid plans)",
  },
  operation: {
    inputFields: [
      { key: "payload_json", label: "Request Body (JSON)", type: "text", required: false },
    ],
    perform: async (z, bundle) => {
      const res = await z.request({
        url: "https://api.ocpphook.dev/v1/ocmf/verify",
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
