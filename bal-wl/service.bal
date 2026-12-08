import ballerina/http;
import ballerina/os;

configurable int port = 8080;

service / on new http:Listener(port) {
    resource function get probe() returns json|error {
        string target = os:getEnv("TARGET_URL");
        if target == "" {
            return {'from: "bal-wl", target: "", result: "TARGET_URL unset"};
        }
        http:Client c = check new (target);
        json|error r = c->get("/hello");
        if r is error {
            return {'from: "bal-wl", target: target, result: r.message()};
        }
        return {'from: "bal-wl", target: target, result: r};
    }
}
