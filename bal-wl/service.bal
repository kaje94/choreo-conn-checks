import ballerina/http;
import ballerina/os;

configurable int port = 8080;

service / on new http:Listener(port) {
    resource function get check() returns json {
        string target = os:getEnv("TARGET_URL");
        if target == "" {
            return {'from: "bal-wl", target: "", result: "TARGET_URL unset"};
        }
        http:Client|error c = new (target);
        if c is error {
            return {'from: "bal-wl", target, result: c.message()};
        }
        json|error r = c->get("/hello");
        return {'from: "bal-wl", target, result: r is error ? r.message() : r};
    }
}
