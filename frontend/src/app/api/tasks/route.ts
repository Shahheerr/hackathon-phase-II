// frontend/src/app/api/tasks/route.ts
// API proxy for tasks - authenticates with backend using session
import { auth } from "@/lib/server-auth";
import { headers } from "next/headers";
import { NextRequest, NextResponse } from "next/server";

const BACKEND_URL = process.env.BACKEND_URL || "http://localhost:8000";

async function getSessionUser() {
    try {
        const session = await auth.api.getSession({
            headers: await headers(),
        });
        return session?.user || null;
    } catch {
        return null;
    }
}

export async function GET(request: NextRequest) {
    const user = await getSessionUser();
    if (!user) {
        return NextResponse.json({ detail: "Not authenticated" }, { status: 401 });
    }

    const searchParams = request.nextUrl.searchParams;
    const url = `${BACKEND_URL}/api/v1/tasks?${searchParams}`;

    try {
        const response = await fetch(url, {
            headers: {
                "Content-Type": "application/json",
                "X-User-Id": user.id,
            },
        });

        const data = await response.json();
        return NextResponse.json(data, { status: response.status });
    } catch (_error) {
        return NextResponse.json({ detail: "Backend error" }, { status: 500 });
    }
}

export async function POST(request: NextRequest) {
    const user = await getSessionUser();
    if (!user) {
        return NextResponse.json({ detail: "Not authenticated" }, { status: 401 });
    }

    const body = await request.json();

    try {
        const response = await fetch(`${BACKEND_URL}/api/v1/tasks`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "X-User-Id": user.id,
            },
            body: JSON.stringify(body),
        });

        const data = await response.json();
        return NextResponse.json(data, { status: response.status });
    } catch (_error) {
        return NextResponse.json({ detail: "Backend error" }, { status: 500 });
    }
}
