-- Remove the fictional filmed sign-up (hannah.demo@example.com) from the FILMING database only, so each
-- capture starts with no Hannah: she can only sign up once, and the filming copy inherits whatever the
-- shared sandbox holds. Run by film-setup.sh against studio_film_sandbox; never against another database.
begin;
do $$ begin if current_database() <> 'studio_film_sandbox' then raise exception 'film-reset-hannah runs on studio_film_sandbox only'; end if; end $$;
create temp table h as select person_id as id from person_identifier where value = 'hannah.demo@example.com';
delete from message where person_id in (select id from h);
delete from scheduled_action where enrolment_id in (select id from enrolment where person_id in (select id from h));
delete from enrolment where person_id in (select id from h);
delete from booking_link where booking_id in (select id from booking where person_id in (select id from h));
delete from campaign_recipient where person_id in (select id from h);
delete from inbound_message where person_id in (select id from h);
delete from form_submission where person_id in (select id from h);
delete from consent where person_id in (select id from h);
delete from person_tag where person_id in (select id from h);
delete from booking where person_id in (select id from h);
-- event is append-only by trigger (right for real data); this throwaway copy lifts it for one statement
alter table event disable trigger user;
delete from event where person_id in (select id from h);
alter table event enable trigger user;
delete from person_identifier where person_id in (select id from h);
delete from person where id in (select id from h);
commit;
