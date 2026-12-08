import ballerina/http;

configurable int port = 8080;

service / on new http:Listener(port) {
    resource function get hello() returns map<string> {
        return {'from: "target-api", version: "2"};
    }
}
