<?php

declare(strict_types=1);

namespace Crawlora\Producthunt;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'producthunt';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 11;
    public const OPERATION_IDS = ["producthunt-about", "producthunt-alternatives", "producthunt-category", "producthunt-category-products", "producthunt-customers", "producthunt-launches", "producthunt-leaderboard", "producthunt-makers", "producthunt-product", "producthunt-reviews", "producthunt-search"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"producthunt-about": {"bodyParam": null, "bodyRequired": false, "id": "producthunt-about", "method": "GET", "params": [{"description": "Product Hunt slug", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "\"producthunt\""}], "path": "/producthunt/product/{id}/about", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "producthunt-alternatives": {"bodyParam": null, "bodyRequired": false, "id": "producthunt-alternatives", "method": "GET", "params": [{"description": "Product Hunt slug", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "\"clico\""}, {"default": 10, "description": "Page size", "in": "query", "name": "first", "type": "integer"}, {"description": "Pagination cursor", "in": "query", "name": "cursor", "type": "string"}, {"default": "most_relevant", "description": "Sort order", "in": "query", "name": "order", "type": "string"}, {"description": "Comma-separated tag slugs", "in": "query", "name": "tags", "type": "string"}], "path": "/producthunt/product/{id}/alternatives", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "first", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"in": "query", "name": "order", "type": "string"}, {"in": "query", "name": "tags", "type": "string"}], "security": ["ApiKeyAuth"]}, "producthunt-category": {"bodyParam": null, "bodyRequired": false, "id": "producthunt-category", "method": "GET", "params": [{"description": "Product Hunt category slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "\"vibe-coding\""}], "path": "/producthunt/category/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "producthunt-category-products": {"bodyParam": null, "bodyRequired": false, "id": "producthunt-category-products", "method": "GET", "params": [{"description": "Product Hunt category slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "\"developer-tools\""}, {"description": "Pagination cursor from a previous response's end_cursor", "in": "query", "name": "cursor", "type": "string"}, {"default": 15, "description": "Page size (number of products)", "in": "query", "name": "page_size", "type": "integer"}, {"default": true, "description": "Accepted for compatibility; no longer affects results", "in": "query", "name": "featured_only", "type": "boolean"}, {"default": "highest_rated", "description": "Accepted for compatibility; no longer affects results", "in": "query", "name": "order", "type": "string"}, {"default": 1, "description": "Accepted for compatibility; use cursor to paginate", "in": "query", "name": "page", "type": "integer"}, {"description": "Accepted for compatibility; no longer affects results", "in": "query", "name": "tags", "type": "string"}], "path": "/producthunt/category/{slug}/products", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cursor", "type": "string"}, {"in": "query", "name": "page_size", "type": "integer"}, {"in": "query", "name": "featured_only", "type": "boolean"}, {"in": "query", "name": "order", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "tags", "type": "string"}], "security": ["ApiKeyAuth"]}, "producthunt-customers": {"bodyParam": null, "bodyRequired": false, "id": "producthunt-customers", "method": "GET", "params": [{"description": "Product Hunt slug", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "\"openai\""}, {"default": "customers", "description": "Product Hunt customers order", "enum": ["customers", "latest_launch"], "in": "query", "name": "order", "type": "string"}, {"default": 1, "description": "Page number", "in": "query", "name": "page", "type": "integer"}, {"default": 10, "description": "Results per page", "in": "query", "name": "page_size", "type": "integer"}], "path": "/producthunt/product/{id}/customers", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"enum": ["customers", "latest_launch"], "in": "query", "name": "order", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "producthunt-launches": {"bodyParam": null, "bodyRequired": false, "id": "producthunt-launches", "method": "GET", "params": [{"description": "Product Hunt slug", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "\"openai\""}, {"description": "Pagination cursor", "in": "query", "name": "cursor", "type": "string"}, {"default": "DATE", "description": "Product Hunt launch order", "in": "query", "name": "order", "type": "string", "x-example": "DATE"}], "path": "/producthunt/product/{id}/launches", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cursor", "type": "string"}, {"in": "query", "name": "order", "type": "string"}], "security": ["ApiKeyAuth"]}, "producthunt-leaderboard": {"bodyParam": null, "bodyRequired": false, "id": "producthunt-leaderboard", "method": "GET", "params": [{"default": "daily", "description": "Leaderboard scope: daily, weekly, monthly, yearly", "enum": ["daily", "weekly", "monthly", "yearly"], "in": "query", "name": "scope", "type": "string"}, {"description": "Anchor date in YYYY-MM-DD format. Used to derive missing year/month/day/week values.", "format": "date", "in": "query", "name": "date", "type": "string", "x-example": "2026-01-29"}, {"description": "Leaderboard year override", "in": "query", "name": "year", "type": "integer", "x-example": 2026}, {"description": "Daily/monthly month override", "in": "query", "name": "month", "type": "integer", "x-example": 1}, {"description": "Daily day override", "in": "query", "name": "day", "type": "integer", "x-example": 29}, {"description": "Weekly ISO week override", "in": "query", "name": "week", "type": "integer", "x-example": 5}, {"default": true, "description": "Featured launches only. Set false on a daily request to list every launch of the day.", "in": "query", "name": "featured", "type": "boolean"}, {"description": "Ranking order override. Defaults to scope rank enum.", "in": "query", "name": "order", "type": "string"}, {"description": "Pagination cursor: the `end_cursor` of the previous page.", "in": "query", "name": "cursor", "type": "string"}], "path": "/producthunt/leaderboard", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["daily", "weekly", "monthly", "yearly"], "in": "query", "name": "scope", "type": "string"}, {"in": "query", "name": "date", "type": "string"}, {"in": "query", "name": "year", "type": "integer"}, {"in": "query", "name": "month", "type": "integer"}, {"in": "query", "name": "day", "type": "integer"}, {"in": "query", "name": "week", "type": "integer"}, {"in": "query", "name": "featured", "type": "boolean"}, {"in": "query", "name": "order", "type": "string"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "producthunt-makers": {"bodyParam": null, "bodyRequired": false, "id": "producthunt-makers", "method": "GET", "params": [{"description": "Product Hunt slug", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "\"clico\""}, {"description": "Pagination cursor", "in": "query", "name": "cursor", "type": "string"}], "path": "/producthunt/product/{id}/makers", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "producthunt-product": {"bodyParam": null, "bodyRequired": false, "id": "producthunt-product", "method": "GET", "params": [{"description": "Product Hunt slug or numeric ID", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "\"chronicle-6\""}], "path": "/producthunt/product/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "producthunt-reviews": {"bodyParam": null, "bodyRequired": false, "id": "producthunt-reviews", "method": "GET", "params": [{"description": "Product Hunt slug", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "\"clico\""}], "path": "/producthunt/product/{id}/reviews", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "producthunt-search": {"bodyParam": null, "bodyRequired": false, "id": "producthunt-search", "method": "GET", "params": [{"description": "Search keywords", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "\"ai\""}, {"default": "product", "description": "Result type: **product** (default), **user**, or **launch**", "enum": ["product", "user", "launch"], "in": "query", "name": "type", "type": "string"}, {"description": "Page number (1-based)", "in": "query", "minimum": 1, "name": "page", "type": "integer", "x-example": 2}, {"default": false, "description": "Launch search only: featured launches only", "in": "query", "name": "featured", "type": "boolean"}, {"description": "Launch search only: comma-separated topic slugs", "in": "query", "name": "topics", "type": "string", "x-example": "ai-chatbots,chrome-extensions"}], "path": "/producthunt/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"enum": ["product", "user", "launch"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "featured", "type": "boolean"}, {"in": "query", "name": "topics", "type": "string"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-producthunt-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function category(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("producthunt-category", $params, $responseType);
    }
    public function category_products(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("producthunt-category-products", $params, $responseType);
    }
    public function leaderboard(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("producthunt-leaderboard", $params, $responseType);
    }
    public function product(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("producthunt-product", $params, $responseType);
    }
    public function about(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("producthunt-about", $params, $responseType);
    }
    public function alternatives(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("producthunt-alternatives", $params, $responseType);
    }
    public function customers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("producthunt-customers", $params, $responseType);
    }
    public function launches(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("producthunt-launches", $params, $responseType);
    }
    public function makers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("producthunt-makers", $params, $responseType);
    }
    public function reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("producthunt-reviews", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("producthunt-search", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
