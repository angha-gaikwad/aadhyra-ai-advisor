
-- Aadhyra Intern Assessment: Sample Supabase Schema & Seed Data

-- 1. Courses Table
CREATE TABLE IF NOT EXISTS public.courses (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    title TEXT NOT NULL,
    category TEXT NOT NULL,
    target_level TEXT NOT NULL,
    skills TEXT NOT NULL,
    is_active BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- 2. Student Recommendations Table
CREATE TABLE IF NOT EXISTS public.student_recommendations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    student_name TEXT NOT NULL,
    student_level TEXT NOT NULL,
    student_goal TEXT NOT NULL,
    recommended_course_id UUID NOT NULL REFERENCES public.courses(id) ON DELETE RESTRICT,
    ai_reason TEXT NOT NULL,
    study_tip TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- 3. Insert Sample Aadhyra Courses
INSERT INTO public.courses (title, category, target_level, skills) VALUES
    ('AI & Prompt Engineering Basics', 'AI', '10th-12th', 'ChatGPT, structured prompting, study productivity'),
    ('Python Programming Foundations', 'Coding', 'Beginner / 10th-College', 'Python syntax, loops, functions, problem solving'),
    ('Communication & Public Speaking', 'Soft Skills', '10th-12th', 'Stage confidence, fluency, group discussion'),
    ('Full-Stack Web & Supabase Intro', 'Tech', 'College', 'HTML, JavaScript, REST APIs, PostgreSQL, Supabase'),
    ('Career Clarity & Interview Prep', 'Career', '12th-College', 'Resume writing, LinkedIn profile, mock interviews'),
    ('Data Analytics with Python', 'Data & AI', 'College', 'Pandas, data cleaning, charts, real-world datasets');

-- 4. Enable Row Level Security
ALTER TABLE public.courses ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.student_recommendations ENABLE ROW LEVEL SECURITY;

-- Allow reading active courses
CREATE POLICY "Allow read active courses"
    ON public.courses FOR SELECT
    USING (is_active = true);

-- Allow inserting recommendations
CREATE POLICY "Allow insert recommendations"
    ON public.student_recommendations FOR INSERT
    WITH CHECK (true);

-- Allow reading recommendations
CREATE POLICY "Allow read recommendations"
    ON public.student_recommendations FOR SELECT
    USING (true);
