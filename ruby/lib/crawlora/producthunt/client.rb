require "json"
require "net/http"
require "uri"

module Crawlora
  module Producthunt
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"producthunt-about": {"bodyParam": null, "bodyRequired": false, "id": "producthunt-about", "method": "GET", "params": [{"description": "Product Hunt slug", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "\"producthunt\""}], "path": "/producthunt/product/{id}/about", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "producthunt-alternatives": {"bodyParam": null, "bodyRequired": false, "id": "producthunt-alternatives", "method": "GET", "params": [{"description": "Product Hunt slug", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "\"clico\""}, {"default": 10, "description": "Page size", "in": "query", "name": "first", "type": "integer"}, {"description": "Pagination cursor", "in": "query", "name": "cursor", "type": "string"}, {"default": "most_relevant", "description": "Sort order", "in": "query", "name": "order", "type": "string"}, {"description": "Comma-separated tag slugs", "in": "query", "name": "tags", "type": "string"}], "path": "/producthunt/product/{id}/alternatives", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "first", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"in": "query", "name": "order", "type": "string"}, {"in": "query", "name": "tags", "type": "string"}], "security": ["ApiKeyAuth"]}, "producthunt-category": {"bodyParam": null, "bodyRequired": false, "id": "producthunt-category", "method": "GET", "params": [{"description": "Product Hunt category slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "\"vibe-coding\""}], "path": "/producthunt/category/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "producthunt-category-products": {"bodyParam": null, "bodyRequired": false, "id": "producthunt-category-products", "method": "GET", "params": [{"description": "Product Hunt category slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "\"developer-tools\""}, {"description": "Pagination cursor from a previous response's end_cursor", "in": "query", "name": "cursor", "type": "string"}, {"default": 15, "description": "Page size (number of products)", "in": "query", "name": "page_size", "type": "integer"}, {"default": true, "description": "Accepted for compatibility; no longer affects results", "in": "query", "name": "featured_only", "type": "boolean"}, {"default": "highest_rated", "description": "Accepted for compatibility; no longer affects results", "in": "query", "name": "order", "type": "string"}, {"default": 1, "description": "Accepted for compatibility; use cursor to paginate", "in": "query", "name": "page", "type": "integer"}, {"description": "Accepted for compatibility; no longer affects results", "in": "query", "name": "tags", "type": "string"}], "path": "/producthunt/category/{slug}/products", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cursor", "type": "string"}, {"in": "query", "name": "page_size", "type": "integer"}, {"in": "query", "name": "featured_only", "type": "boolean"}, {"in": "query", "name": "order", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "tags", "type": "string"}], "security": ["ApiKeyAuth"]}, "producthunt-customers": {"bodyParam": null, "bodyRequired": false, "id": "producthunt-customers", "method": "GET", "params": [{"description": "Product Hunt slug", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "\"openai\""}, {"default": "customers", "description": "Product Hunt customers order", "enum": ["customers", "latest_launch"], "in": "query", "name": "order", "type": "string"}, {"default": 1, "description": "Page number", "in": "query", "name": "page", "type": "integer"}, {"default": 10, "description": "Results per page", "in": "query", "name": "page_size", "type": "integer"}], "path": "/producthunt/product/{id}/customers", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"enum": ["customers", "latest_launch"], "in": "query", "name": "order", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "producthunt-launches": {"bodyParam": null, "bodyRequired": false, "id": "producthunt-launches", "method": "GET", "params": [{"description": "Product Hunt slug", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "\"openai\""}, {"description": "Pagination cursor", "in": "query", "name": "cursor", "type": "string"}, {"default": "DATE", "description": "Product Hunt launch order", "in": "query", "name": "order", "type": "string", "x-example": "DATE"}], "path": "/producthunt/product/{id}/launches", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cursor", "type": "string"}, {"in": "query", "name": "order", "type": "string"}], "security": ["ApiKeyAuth"]}, "producthunt-leaderboard": {"bodyParam": null, "bodyRequired": false, "id": "producthunt-leaderboard", "method": "GET", "params": [{"default": "daily", "description": "Leaderboard scope: daily, weekly, monthly, yearly", "enum": ["daily", "weekly", "monthly", "yearly"], "in": "query", "name": "scope", "type": "string"}, {"description": "Anchor date in YYYY-MM-DD format. Used to derive missing year/month/day/week values.", "format": "date", "in": "query", "name": "date", "type": "string", "x-example": "2026-01-29"}, {"description": "Leaderboard year override", "in": "query", "name": "year", "type": "integer", "x-example": 2026}, {"description": "Daily/monthly month override", "in": "query", "name": "month", "type": "integer", "x-example": 1}, {"description": "Daily day override", "in": "query", "name": "day", "type": "integer", "x-example": 29}, {"description": "Weekly ISO week override", "in": "query", "name": "week", "type": "integer", "x-example": 5}, {"default": true, "description": "Featured launches only. Set false on a daily request to list every launch of the day.", "in": "query", "name": "featured", "type": "boolean"}, {"description": "Ranking order override. Defaults to scope rank enum.", "in": "query", "name": "order", "type": "string"}, {"description": "Pagination cursor: the `end_cursor` of the previous page.", "in": "query", "name": "cursor", "type": "string"}], "path": "/producthunt/leaderboard", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["daily", "weekly", "monthly", "yearly"], "in": "query", "name": "scope", "type": "string"}, {"in": "query", "name": "date", "type": "string"}, {"in": "query", "name": "year", "type": "integer"}, {"in": "query", "name": "month", "type": "integer"}, {"in": "query", "name": "day", "type": "integer"}, {"in": "query", "name": "week", "type": "integer"}, {"in": "query", "name": "featured", "type": "boolean"}, {"in": "query", "name": "order", "type": "string"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "producthunt-makers": {"bodyParam": null, "bodyRequired": false, "id": "producthunt-makers", "method": "GET", "params": [{"description": "Product Hunt slug", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "\"clico\""}, {"description": "Pagination cursor", "in": "query", "name": "cursor", "type": "string"}], "path": "/producthunt/product/{id}/makers", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "producthunt-product": {"bodyParam": null, "bodyRequired": false, "id": "producthunt-product", "method": "GET", "params": [{"description": "Product Hunt slug or numeric ID", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "\"chronicle-6\""}], "path": "/producthunt/product/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "producthunt-reviews": {"bodyParam": null, "bodyRequired": false, "id": "producthunt-reviews", "method": "GET", "params": [{"description": "Product Hunt slug", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "\"clico\""}], "path": "/producthunt/product/{id}/reviews", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "producthunt-search": {"bodyParam": null, "bodyRequired": false, "id": "producthunt-search", "method": "GET", "params": [{"description": "Search keywords", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "\"ai\""}, {"default": "product", "description": "Result type: **product** (default), **user**, or **launch**", "enum": ["product", "user", "launch"], "in": "query", "name": "type", "type": "string"}, {"description": "Page number (1-based)", "in": "query", "minimum": 1, "name": "page", "type": "integer", "x-example": 2}, {"default": false, "description": "Launch search only: featured launches only", "in": "query", "name": "featured", "type": "boolean"}, {"description": "Launch search only: comma-separated topic slugs", "in": "query", "name": "topics", "type": "string", "x-example": "ai-chatbots,chrome-extensions"}], "path": "/producthunt/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"enum": ["product", "user", "launch"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "featured", "type": "boolean"}, {"in": "query", "name": "topics", "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["producthunt-about", "producthunt-alternatives", "producthunt-category", "producthunt-category-products", "producthunt-customers", "producthunt-launches", "producthunt-leaderboard", "producthunt-makers", "producthunt-product", "producthunt-reviews", "producthunt-search"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-producthunt-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('category') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('producthunt-category', params, response_type: response_type)
      end
      define_method('category_products') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('producthunt-category-products', params, response_type: response_type)
      end
      define_method('leaderboard') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('producthunt-leaderboard', params, response_type: response_type)
      end
      define_method('product') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('producthunt-product', params, response_type: response_type)
      end
      define_method('about') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('producthunt-about', params, response_type: response_type)
      end
      define_method('alternatives') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('producthunt-alternatives', params, response_type: response_type)
      end
      define_method('customers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('producthunt-customers', params, response_type: response_type)
      end
      define_method('launches') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('producthunt-launches', params, response_type: response_type)
      end
      define_method('makers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('producthunt-makers', params, response_type: response_type)
      end
      define_method('reviews') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('producthunt-reviews', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('producthunt-search', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
