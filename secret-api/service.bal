import ballerina/crypto;
import ballerina/http;

configurable int port = 8080;
// A secret: reported only as its length and a SHA-256 prefix, never echoed.
configurable string apiKey = ?;
configurable string units = "metric";

service / on new http:Listener(port) {
    resource function get check() returns map<json> {
        string digest = crypto:hashSha256(apiKey.toBytes()).toBase16();
        return {keyLength: apiKey.length(), keySha256Prefix: digest.substring(0, 8), units};
    }
}
