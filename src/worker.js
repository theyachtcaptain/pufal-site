// Serves the static site. Any other hostname (www, the workers.dev address)
// is redirected permanently to https://aaronpufal.com so search engines see one site.
const HOST = "aaronpufal.com";
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.hostname !== HOST && url.hostname !== "localhost" && url.hostname !== "127.0.0.1") {
      url.hostname = HOST;
      url.protocol = "https:";
      url.port = "";
      return Response.redirect(url.toString(), 301);
    }
    return env.ASSETS.fetch(request);
  },
};
